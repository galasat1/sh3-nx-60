# host rexglue: SDK SH3 khac SHH (rex_app, threading...) nhung cung SDK; thu dung lai build host rieng cho chac
cd ~/sh3_lsfg/src
# file bi .gitignore bo sot trong repo SH3: lay tu SHH
S=~/shh_lsfg/src/sdk/thirdparty
for f in FFmpeg/config.h FFmpeg/libavutil/avconfig.h FFmpeg/libavutil/ffversion.h; do [ -f sdk/thirdparty/$f ] || cp -v $S/$f sdk/thirdparty/$f; done
[ -d sdk/thirdparty/vulkan-loader/loader/generated ] || cp -r $S/vulkan-loader/loader/generated sdk/thirdparty/vulkan-loader/loader/
CC=clang-20 CXX=clang++-20 cmake -S sdk -B out/host -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DREXGLUE_ENABLE_TRACY=OFF -DCMAKE_C_FLAGS=-march=native -DCMAKE_CXX_FLAGS=-march=native -DCMAKE_CXX_STANDARD=23 > ~/sh3_lsfg/build_host.log 2>&1 \
  && cmake --build out/host --target rexglue -j7 >> ~/sh3_lsfg/build_host.log 2>&1 && echo HOST_XONG || { echo HOST_LOI; tail -30 ~/sh3_lsfg/build_host.log; }
find sdk/out out/host -name rexglue -type f | head
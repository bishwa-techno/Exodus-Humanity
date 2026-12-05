package org.exodus.genesisprobe;
final class NativeBridge {
    static { System.loadLibrary("genesis_android_probe"); }
    private NativeBridge() {}
    static native long start();
    static native boolean attach(long handle, android.view.Surface surface, int width, int height);
    static native boolean detach(long handle);
    static native boolean resize(long handle, int width, int height);
    static native boolean quality(long handle, int quality);
    static native boolean pause(long handle, boolean paused);
    static native boolean reset(long handle);
    static native boolean lose(long handle);
    static native boolean camera(long handle, float yaw, float pitch, float distance);
    static native String stats(long handle);
    static native boolean stop(long handle);
}

package org.wifemanager.app.adapter;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.os.AsyncTask;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.appcompat.content.res.AppCompatResources;
import androidx.recyclerview.widget.RecyclerView;

import org.wifemanager.app.R;
import org.wifemanager.app.manager.WifeManager;
import org.wifemanager.app.model.Wife;

import java.io.File;
import java.util.ArrayList;
import java.util.List;

/**
 * 首页老婆图片轮播适配器（用于 ViewPager2）
 */
public class CarouselAdapter extends RecyclerView.Adapter<CarouselAdapter.VH> {

    private List<Wife> data = new ArrayList<>();
    private final Context context;
    private final WifeManager manager;

    public CarouselAdapter(Context context) {
        this.context = context;
        this.manager = WifeManager.getInstance(context);
    }

    public void setData(List<Wife> list) {
        this.data = list != null ? list : new ArrayList<>();
        notifyDataSetChanged();
    }

    @NonNull
    @Override
    public VH onCreateViewHolder(@NonNull ViewGroup parent, int viewType) {
        View v = LayoutInflater.from(parent.getContext())
                .inflate(R.layout.item_carousel, parent, false);
        return new VH(v);
    }

    @Override
    public void onBindViewHolder(@NonNull VH holder, int position) {
        Wife w = data.get(position);
        holder.tvName.setText(w.getName());
        holder.tvIp.setText(w.getIp());

        // 加载头像
        File imgFile = manager.getImageFile(w.getImage());
        holder.ivImage.setTag(w.getImage());
        holder.ivImage.setImageDrawable(AppCompatResources.getDrawable(context, R.drawable.ic_avatar_placeholder));
        if (imgFile != null) {
            new LoadImageTask(holder.ivImage, w.getImage()).execute(imgFile);
        }
    }

    @Override
    public int getItemCount() {
        return data.size();
    }

    /** 异步加载图片 */
    private static class LoadImageTask extends AsyncTask<File, Void, Bitmap> {
        private final ImageView iv;
        private final String tag;

        LoadImageTask(ImageView iv, String tag) {
            this.iv = iv;
            this.tag = tag;
        }

        @Override
        protected Bitmap doInBackground(File... files) {
            try {
                BitmapFactory.Options opts = new BitmapFactory.Options();
                opts.inJustDecodeBounds = true;
                BitmapFactory.decodeFile(files[0].getAbsolutePath(), opts);
                int sample = 1;
                while (opts.outWidth / sample > 320 || opts.outHeight / sample > 320) {
                    sample *= 2;
                }
                opts.inJustDecodeBounds = false;
                opts.inSampleSize = sample;
                return BitmapFactory.decodeFile(files[0].getAbsolutePath(), opts);
            } catch (Exception e) {
                return null;
            }
        }

        @Override
        protected void onPostExecute(Bitmap bitmap) {
            if (bitmap != null && tag.equals(iv.getTag())) {
                iv.setImageBitmap(bitmap);
            } else {
                iv.setImageDrawable(AppCompatResources.getDrawable(iv.getContext(), R.drawable.ic_avatar_placeholder));
            }
        }
    }

    static class VH extends RecyclerView.ViewHolder {
        ImageView ivImage;
        TextView tvName, tvIp;

        VH(@NonNull View itemView) {
            super(itemView);
            ivImage = itemView.findViewById(R.id.iv_carousel_image);
            tvName = itemView.findViewById(R.id.tv_carousel_name);
            tvIp = itemView.findViewById(R.id.tv_carousel_ip);
        }
    }
}
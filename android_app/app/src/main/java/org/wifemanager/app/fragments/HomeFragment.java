package org.wifemanager.app.fragments;

import android.graphics.drawable.Drawable;
import android.os.Bundle;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;

import java.io.File;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;
import androidx.viewpager2.widget.ViewPager2;

import org.wifemanager.app.R;
import org.wifemanager.app.adapter.CarouselAdapter;
import org.wifemanager.app.model.Wife;
import org.wifemanager.app.manager.WifeManager;

import java.util.ArrayList;
import java.util.List;

/**
 * 首页：统计卡片 + 生日提醒 + 随机推荐 + 老婆图片轮播
 */
public class HomeFragment extends Fragment {

    public static HomeFragment newInstance() {
        return new HomeFragment();
    }

    private CarouselAdapter carouselAdapter;
    private ViewPager2 viewPager;
    private LinearLayout indicatorContainer;

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater, @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {
        View view = inflater.inflate(R.layout.fragment_home, container, false);

        // 初始化轮播
        viewPager = view.findViewById(R.id.vp_carousel);
        indicatorContainer = view.findViewById(R.id.ll_carousel_indicators);
        TextView tvCarouselCount = view.findViewById(R.id.tv_carousel_count);

        carouselAdapter = new CarouselAdapter(requireContext());
        viewPager.setAdapter(carouselAdapter);

        refresh(view);
        return view;
    }

    public void refresh(View view) {
        if (view == null || getContext() == null) return;
        WifeManager mgr = WifeManager.getInstance(getContext());

        // 统计卡片
        TextView tvTotal = view.findViewById(R.id.tv_total);
        TextView tvFav = view.findViewById(R.id.tv_fav);
        TextView tvUpcoming = view.findViewById(R.id.tv_upcoming);
        TextView tvCat = view.findViewById(R.id.tv_category);

        tvTotal.setText(String.valueOf(mgr.getWifeCount()));
        tvFav.setText(String.valueOf(mgr.getFavorites().size()));
        tvUpcoming.setText(String.valueOf(mgr.getUpcomingBirthdays(30).size()));
        tvCat.setText(String.valueOf(mgr.getCategories().size()));

        // 生日提醒
        LinearLayout bdList = view.findViewById(R.id.birthday_list);
        bdList.removeAllViews();
        List<Object[]> upcoming = mgr.getUpcomingBirthdays(30);
        if (upcoming.isEmpty()) {
            bdList.addView(makeTextItem(getString(R.string.no_upcoming), true));
        } else {
            int limit = Math.min(upcoming.size(), 3);
            for (int i = 0; i < limit; i++) {
                Wife w = (Wife) upcoming.get(i)[0];
                int days = (int) upcoming.get(i)[1];
                bdList.addView(makeTextItem(w.getName() + " (" + w.getIp() + ") - 还有 " + days + " 天", false));
            }
        }

        // 随机推荐
        TextView tvRandom = view.findViewById(R.id.tv_random);
        Wife wife = mgr.getRandomWife();
        String info;
        if (wife != null) {
            int cd = wife.getBirthdayCountdown();
            String cdText = cd >= 0 ? " | 生日倒计时: " + cd + "天" : "";
            info = wife.getName() + " (" + wife.getIp() + ")\n"
                    + "年龄: " + wife.getOld() + " | 生日: " + wife.getBirthday() + cdText + "\n"
                    + "喜好: " + wife.getLove();
            if (wife.isFavorite()) info += "\n★ 已收藏";
        } else {
            info = getString(R.string.no_wife);
        }
        tvRandom.setText(info);

        // 刷新推荐按钮
        Button btnRefresh = view.findViewById(R.id.btn_refresh);
        btnRefresh.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                refresh(view);
            }
        });

        // 轮播：筛选有图片的老婆
        List<Wife> withImages = new ArrayList<>();
        for (Wife w : mgr.getAllWives()) {
            if (w.getImage() != null && !w.getImage().isEmpty()) {
                File imgFile = mgr.getImageFile(w.getImage());
                if (imgFile != null && imgFile.exists()) {
                    withImages.add(w);
                }
            }
        }

        carouselAdapter.setData(withImages);

        TextView tvCarouselCount = view.findViewById(R.id.tv_carousel_count);
        if (withImages.isEmpty()) {
            tvCarouselCount.setText(getString(R.string.carousel_no_images));
        } else {
            tvCarouselCount.setText(withImages.size() + " 张");
        }

        // 更新指示器
        updateIndicators(withImages.size());
    }

    private void updateIndicators(int count) {
        if (indicatorContainer == null) return;
        indicatorContainer.removeAllViews();
        if (count <= 1) return;

        int dotSize = (int) (getResources().getDisplayMetrics().density * 8);
        int margin = (int) (getResources().getDisplayMetrics().density * 4);

        for (int i = 0; i < count; i++) {
            View dot = new View(getContext());
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(dotSize, dotSize);
            lp.setMargins(margin, 0, margin, 0);
            dot.setLayoutParams(lp);
            dot.setBackgroundResource(i == 0 ? R.drawable.dot_active : R.drawable.dot_inactive);
            indicatorContainer.addView(dot);
        }

        viewPager.registerOnPageChangeCallback(new ViewPager2.OnPageChangeCallback() {
            @Override
            public void onPageSelected(int position) {
                super.onPageSelected(position);
                for (int i = 0; i < indicatorContainer.getChildCount(); i++) {
                    View dot = indicatorContainer.getChildAt(i);
                    dot.setBackgroundResource(i == position ? R.drawable.dot_active : R.drawable.dot_inactive);
                }
            }
        });
    }

    private TextView makeTextItem(String text, boolean dim) {
        TextView tv = new TextView(getContext());
        tv.setText(text);
        tv.setTextSize(12);
        if (dim) {
            tv.setTextColor(getResources().getColor(R.color.text_dim, null));
        } else {
            tv.setTextColor(getResources().getColor(R.color.text, null));
        }
        return tv;
    }
}
package org.wifemanager.app.fragments;

import android.os.Bundle;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;

import org.wifemanager.app.R;
import org.wifemanager.app.model.Wife;
import org.wifemanager.app.manager.WifeManager;

import java.util.List;
import java.util.Map;

/**
 * 分类管理页：按 IP / 来源分组展示。
 */
public class CategoryFragment extends Fragment {

    public static CategoryFragment newInstance() {
        return new CategoryFragment();
    }

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater, @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {
        View view = inflater.inflate(R.layout.fragment_category, container, false);
        LinearLayout containerLayout = view.findViewById(R.id.category_container);

        WifeManager mgr = WifeManager.getInstance(requireContext());
        Map<String, List<Wife>> categories = mgr.getCategories();

        if (categories.isEmpty()) {
            TextView tv = new TextView(requireContext());
            tv.setText(R.string.no_category);
            tv.setTextColor(getResources().getColor(R.color.text_dim, null));
            tv.setTextSize(14);
            containerLayout.addView(tv);
            return view;
        }

        for (Map.Entry<String, List<Wife>> entry : categories.entrySet()) {
            String ip = entry.getKey();
            List<Wife> wives = entry.getValue();

            // 分组卡片
            LinearLayout group = new LinearLayout(requireContext());
            group.setOrientation(LinearLayout.VERTICAL);
            int pad = dp(12);
            group.setPadding(pad, pad, pad, pad);
            group.setBackgroundResource(R.drawable.bg_card);
            LinearLayout.LayoutParams glp =
                    new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,
                            ViewGroup.LayoutParams.WRAP_CONTENT);
            glp.setMargins(0, dp(4), 0, dp(4));
            group.setLayoutParams(glp);

            TextView title = new TextView(requireContext());
            title.setText(ip + " (" + wives.size() + " 人)");
            title.setTextSize(14);
            title.setTextColor(getResources().getColor(R.color.accent, null));
            title.setPadding(0, 0, 0, dp(6));
            group.addView(title);

            for (Wife w : wives) {
                int cd = w.getBirthdayCountdown();
                String cdText = cd >= 0 ? " | 倒计时:" + cd + "天" : "";
                String fav = w.isFavorite() ? "★ " : "";
                TextView info = new TextView(requireContext());
                info.setText(fav + w.getName() + " | " + w.getOld() + "岁 | " + w.getBirthday() + cdText + "\n喜好: " + w.getLove());
                info.setTextSize(11);
                info.setTextColor(getResources().getColor(R.color.text, null));
                info.setLayoutParams(new LinearLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
                info.setPadding(0, dp(3), 0, dp(3));
                group.addView(info);
            }

            containerLayout.addView(group);
        }

        return view;
    }

    private int dp(int v) {
        return (int) (getResources().getDisplayMetrics().density * v);
    }
}

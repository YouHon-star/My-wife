package org.wifemanager.app;

import android.os.Bundle;

import androidx.appcompat.app.AppCompatActivity;
import androidx.fragment.app.Fragment;

import com.google.android.material.bottomnavigation.BottomNavigationView;

import org.wifemanager.app.fragments.BirthdayFragment;
import org.wifemanager.app.fragments.CategoryFragment;
import org.wifemanager.app.fragments.HomeFragment;
import org.wifemanager.app.fragments.StatsFragment;
import org.wifemanager.app.fragments.WifeListFragment;

/**
 * 主界面：顶部标题栏 + 底部导航栏 + 5 个 Fragment。
 */
public class MainActivity extends AppCompatActivity {

    private BottomNavigationView bottomNav;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        bottomNav = findViewById(R.id.bottom_nav);
        bottomNav.setOnItemSelectedListener(item -> {
            Fragment fragment = null;
            int id = item.getItemId();
            if (id == R.id.nav_home) {
                fragment = HomeFragment.newInstance();
            } else if (id == R.id.nav_list) {
                fragment = WifeListFragment.newInstance();
            } else if (id == R.id.nav_category) {
                fragment = CategoryFragment.newInstance();
            } else if (id == R.id.nav_birthday) {
                fragment = BirthdayFragment.newInstance();
            } else if (id == R.id.nav_stats) {
                fragment = StatsFragment.newInstance();
            }
            if (fragment != null) {
                getSupportFragmentManager().beginTransaction()
                        .replace(R.id.fragment_container, fragment)
                        .commit();
            }
            return true;
        });

        // 默认选中首页
        if (savedInstanceState == null) {
            if (bottomNav.getMenu().size() > 0) {
                bottomNav.setSelectedItemId(R.id.nav_home);
            }
        }
    }
}

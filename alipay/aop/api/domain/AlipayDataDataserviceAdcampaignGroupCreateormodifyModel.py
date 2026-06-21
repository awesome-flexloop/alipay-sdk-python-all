#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenLbsEntry import OpenLbsEntry
from alipay.aop.api.domain.SearchWord import SearchWord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdcampaignGroupCreateormodifyModel(AlipayModel):
    age_list: Optional[str] = None
    asset: Optional[str] = None
    behavior_list: Optional[str] = None
    bid_type: Optional[str] = None
    boost_budget: Optional[str] = None
    city_level_list: Optional[str] = None
    converted_event: Optional[str] = None
    converted_event_grp: Optional[str] = None
    converted_id: Optional[str] = None
    district: Optional[str] = None
    exclude_customized_crowd_list: Optional[str] = None
    filter_converted_event_list: Optional[str] = None
    filter_converted_scope: Optional[str] = None
    filter_converted_time_range: Optional[str] = None
    filter_taobao_alliance_crowd_time_range: Optional[str] = None
    gender_list: Optional[str] = None
    group_budget: Optional[str] = None
    group_charge: Optional[str] = None
    group_id: Optional[str] = None
    group_inherit: Optional[str] = None
    group_inherit_switch: Optional[str] = None
    group_name: Optional[str] = None
    include_customized_crowd_list: Optional[str] = None
    interest_list: Optional[str] = None
    lbs_list: Optional[List[OpenLbsEntry]] = None
    new_target_roi: Optional[str] = None
    one_boost_status: Optional[str] = None
    os_list: Optional[str] = None
    plan_id: Optional[str] = None
    principal_tag: Optional[str] = None
    promotion_open_traffic_switch: Optional[str] = None
    referral_traffic_switch: Optional[str] = None
    region_list: Optional[str] = None
    region_type: Optional[str] = None
    search_word_list: Optional[List[SearchWord]] = None
    target_cpa: Optional[str] = None
    target_roi: Optional[str] = None
    theme_crowd_list: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitActivity import BenefitActivity
from alipay.aop.api.domain.DisplaySetting import DisplaySetting
from alipay.aop.api.domain.PromoActActivity import PromoActActivity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMiniappLayerCreateModel(AlipayModel):
    activity_name: Optional[str] = None
    benefit_activity_list: Optional[List[BenefitActivity]] = None
    channel_code_list: Optional[str] = None
    city_code_list: Optional[str] = None
    display_setting: Optional[DisplaySetting] = None
    end_time: Optional[str] = None
    fatigue_count: Optional[str] = None
    layer_show_time_begin: Optional[str] = None
    layer_show_time_end: Optional[str] = None
    mrch_crowd_list: Optional[str] = None
    promo_activity_list: Optional[List[PromoActActivity]] = None
    start_time: Optional[str] = None
    target: Optional[str] = None

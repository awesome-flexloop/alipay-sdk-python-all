#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryOrientedRuleInfo import DeliveryOrientedRuleInfo
from alipay.aop.api.domain.DeliveryTargetRegion import DeliveryTargetRegion
from alipay.aop.api.domain.SearchBoxActivityVideoInfo import SearchBoxActivityVideoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSearchBoxactivityModifyModel(AlipayModel):
    action_url: Optional[str] = None
    background_word: Optional[str] = None
    box_activity_id: Optional[str] = None
    end_time: Optional[str] = None
    material_id: Optional[str] = None
    material_type: Optional[str] = None
    merchant_id: Optional[str] = None
    oriented_rule: Optional[DeliveryOrientedRuleInfo] = None
    start_time: Optional[str] = None
    target_appid: Optional[str] = None
    target_appname: Optional[str] = None
    target_regions: Optional[List[DeliveryTargetRegion]] = None
    title: Optional[str] = None
    video_info: Optional[SearchBoxActivityVideoInfo] = None

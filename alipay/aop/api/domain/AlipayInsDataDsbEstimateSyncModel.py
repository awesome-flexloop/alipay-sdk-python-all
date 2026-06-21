#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsDataDsbEstimateResultDetail import InsDataDsbEstimateResultDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataDsbEstimateSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    estimate_detail_list: Optional[List[InsDataDsbEstimateResultDetail]] = None
    estimate_no: Optional[str] = None
    frame_no: Optional[str] = None
    license_no: Optional[str] = None
    repair_corp_properties: Optional[str] = None
    total_damage_amount: Optional[str] = None
    total_remain_value: Optional[str] = None

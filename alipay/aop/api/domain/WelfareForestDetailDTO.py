#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RewardDTO import RewardDTO
from alipay.aop.api.domain.WelfareForestEntityDTO import WelfareForestEntityDTO
from alipay.aop.api.domain.WelfareForestPersonWaterDTO import WelfareForestPersonWaterDTO
from alipay.aop.api.domain.WelfareForestWaterSummaryDTO import WelfareForestWaterSummaryDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WelfareForestDetailDTO(AlipayModel):
    reward_info_list: Optional[List[RewardDTO]] = None
    rewarded_code_list: Optional[str] = None
    welfare_forest_entity: Optional[WelfareForestEntityDTO] = None
    welfare_forest_person_water_info: Optional[WelfareForestPersonWaterDTO] = None
    welfare_forest_water_summary_info: Optional[WelfareForestWaterSummaryDTO] = None

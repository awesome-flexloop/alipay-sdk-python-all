#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ZMGOCycleFlexConfig import ZMGOCycleFlexConfig
from alipay.aop.api.domain.ZMGOCycleWithholdConfig import ZMGOCycleWithholdConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZMGOSettlementConfig(AlipayModel):
    custom_fee_name: Optional[str] = None
    cycle_flex_withhold_config: Optional[ZMGOCycleFlexConfig] = None
    cycle_withhold_config: Optional[ZMGOCycleWithholdConfig] = None
    exp_stop_delay_days: Optional[str] = None
    exp_stop_time: Optional[str] = None
    exp_stop_time_mode: Optional[str] = None
    fulfilltimes_custom_settlement_plan: Optional[str] = None
    settlement_type: Optional[str] = None

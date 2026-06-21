#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncWallstreetCompareflowTransferModel(AlipayModel):
    compare_method_name: Optional[str] = None
    compare_method_param_tp: Optional[str] = None
    compare_service: Optional[str] = None
    parameter_map: Optional[str] = None
    vpc_result: Optional[str] = None

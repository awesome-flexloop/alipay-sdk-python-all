#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenNumberRangeValue import OpenNumberRangeValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenCrowdOperationOptionRequest(AlipayModel):
    number_range_option_value: Optional[OpenNumberRangeValue] = None
    option_code: Optional[str] = None
    option_value_id_list: Optional[str] = None
    option_value_list: Optional[str] = None

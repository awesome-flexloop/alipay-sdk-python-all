#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenOperationOption import OpenOperationOption
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenCrowdOperationOption(AlipayModel):
    option_code: Optional[str] = None
    option_data_type: Optional[str] = None
    option_list: Optional[List[OpenOperationOption]] = None
    option_name: Optional[str] = None

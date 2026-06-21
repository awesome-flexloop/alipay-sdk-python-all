#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanCrowdpoolCreateModel(AlipayModel):
    apply_channel_list: Optional[str] = None
    crowd_code_list: Optional[str] = None
    crowd_name: Optional[str] = None
    operation_type: Optional[str] = None

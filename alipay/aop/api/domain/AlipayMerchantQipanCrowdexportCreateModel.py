#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanCrowdexportCreateModel(AlipayModel):
    crowd_code: Optional[str] = None
    export_channel_type: Optional[str] = None
    out_biz_no: Optional[str] = None

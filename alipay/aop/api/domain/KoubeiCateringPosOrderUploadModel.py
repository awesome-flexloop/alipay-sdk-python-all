#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PosDeviceInfoVO import PosDeviceInfoVO
from alipay.aop.api.domain.PosOrderInfoVO import PosOrderInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosOrderUploadModel(AlipayModel):
    pos_device_infos: Optional[List[PosDeviceInfoVO]] = None
    pos_order_infos: Optional[List[PosOrderInfoVO]] = None
    source_type: Optional[str] = None

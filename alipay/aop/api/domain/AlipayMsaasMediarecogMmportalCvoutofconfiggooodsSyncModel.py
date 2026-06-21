#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OutOfConfigGoodsResult import OutOfConfigGoodsResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmportalCvoutofconfiggooodsSyncModel(AlipayModel):
    device_id: Optional[str] = None
    out_of_config_goods: Optional[List[OutOfConfigGoodsResult]] = None
    transaction_id: Optional[str] = None

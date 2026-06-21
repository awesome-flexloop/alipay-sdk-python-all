#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingAssetTransferdetailQueryModel(AlipayModel):
    scene_code: Optional[str] = None
    scene_param_map: Optional[str] = None
    trade_no: Optional[str] = None
    trans_types: Optional[str] = None

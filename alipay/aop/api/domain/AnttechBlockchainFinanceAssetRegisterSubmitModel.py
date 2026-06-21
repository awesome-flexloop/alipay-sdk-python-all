#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceAssetRegisterSubmitModel(AlipayModel):
    asset_id: Optional[str] = None
    asset_type: Optional[str] = None
    operate: Optional[str] = None
    submit_data: Optional[str] = None

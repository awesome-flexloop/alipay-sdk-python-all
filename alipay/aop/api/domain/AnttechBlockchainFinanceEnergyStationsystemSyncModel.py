#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyStationsystemSyncModel(AlipayModel):
    data_list: Optional[str] = None
    data_type: Optional[str] = None
    product_agreement_code: Optional[str] = None
    real_time: Optional[str] = None
    report_time: Optional[str] = None

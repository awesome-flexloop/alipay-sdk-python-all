#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinancePfQuotaQueryModel(AlipayModel):
    client_no: Optional[str] = None
    crf_type: Optional[str] = None
    id_num: Optional[str] = None
    parm: Optional[str] = None
    platform_id: Optional[str] = None

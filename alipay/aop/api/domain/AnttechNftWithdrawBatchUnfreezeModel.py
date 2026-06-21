#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftWithdrawBatchUnfreezeModel(AlipayModel):
    biz_id: Optional[str] = None
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    nft_id_set: Optional[str] = None

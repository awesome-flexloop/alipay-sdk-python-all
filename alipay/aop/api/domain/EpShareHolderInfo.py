#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EpPaidDetailInfo import EpPaidDetailInfo
from alipay.aop.api.domain.EpPaidInDetailInfo import EpPaidInDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpShareHolderInfo(AlipayModel):
    paid_detail: Optional[EpPaidDetailInfo] = None
    paid_in_detail: Optional[EpPaidInDetailInfo] = None
    paid_in_money: Optional[str] = None
    paid_money: Optional[str] = None
    share_holder: Optional[str] = None
    share_holder_type: Optional[str] = None
    share_holding_ratio: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BannerInfo import BannerInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotReceiptOperationSubmitModel(AlipayModel):
    banner_info: Optional[BannerInfo] = None
    op_type: Optional[str] = None
    pid: Optional[str] = None
    smid: Optional[str] = None

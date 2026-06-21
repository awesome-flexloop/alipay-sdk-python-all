#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantUpcImgRequestVo import MerchantUpcImgRequestVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmportalMerchantupcimgSyncModel(AlipayModel):
    list: Optional[List[MerchantUpcImgRequestVo]] = None

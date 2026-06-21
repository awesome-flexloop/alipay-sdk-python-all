#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantApplyItemInfo import MerchantApplyItemInfo
from alipay.aop.api.domain.MerchantApplyPerformRecordInfo import MerchantApplyPerformRecordInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantApplyInfo(AlipayModel):
    applier: Optional[str] = None
    id: Optional[str] = None
    item_infos: Optional[List[MerchantApplyItemInfo]] = None
    perform_record_infos: Optional[List[MerchantApplyPerformRecordInfo]] = None
    status: Optional[str] = None

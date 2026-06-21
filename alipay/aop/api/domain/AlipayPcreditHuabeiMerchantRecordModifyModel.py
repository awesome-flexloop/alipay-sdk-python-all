#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HbMerchantInfo import HbMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiMerchantRecordModifyModel(AlipayModel):
    action: Optional[str] = None
    aggr_id: Optional[str] = None
    merchant_infos: Optional[List[HbMerchantInfo]] = None
    out_request_no: Optional[str] = None

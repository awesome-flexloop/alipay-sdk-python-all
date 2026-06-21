#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TargetInfo import TargetInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantServiceconsultBatchqueryModel(AlipayModel):
    begin_time: Optional[str] = None
    end_time: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
    target_infos: Optional[List[TargetInfo]] = None

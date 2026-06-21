#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ListDetail import ListDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyUserlistUploadModel(AlipayModel):
    category: Optional[str] = None
    dataorgid: Optional[str] = None
    dataprovider: Optional[str] = None
    encryption_type: Optional[str] = None
    list_info: Optional[List[ListDetail]] = None

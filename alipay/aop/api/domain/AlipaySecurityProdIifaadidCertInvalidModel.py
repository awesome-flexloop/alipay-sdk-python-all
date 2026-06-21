#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IifaaDidCdidDetail import IifaaDidCdidDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdIifaadidCertInvalidModel(AlipayModel):
    batch_number: Optional[str] = None
    bsn: Optional[str] = None
    cdid_list: Optional[List[IifaaDidCdidDetail]] = None
    similar_notice: Optional[str] = None
    time_stamp: Optional[str] = None

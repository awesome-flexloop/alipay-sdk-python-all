#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsCertificateApiDTO import InsCertificateApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsCertificatePaginationList(AlipayModel):
    current_page: Optional[str] = None
    list: Optional[List[InsCertificateApiDTO]] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
    total_page_num: Optional[str] = None

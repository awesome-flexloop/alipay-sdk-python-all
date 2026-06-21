#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AftersaleCertificateInfo import AftersaleCertificateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AftersaleItemInfo(AlipayModel):
    certificate_vo_list: Optional[List[AftersaleCertificateInfo]] = None
    item_cnt: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None

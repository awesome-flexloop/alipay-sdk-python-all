#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GFAOpenAPIOuterTaxInfoDetail import GFAOpenAPIOuterTaxInfoDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIOuterTaxInfo(AlipayModel):
    tax_info_detail_list: Optional[List[GFAOpenAPIOuterTaxInfoDetail]] = None

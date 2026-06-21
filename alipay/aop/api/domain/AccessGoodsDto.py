#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessQuotationDto import AccessQuotationDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessGoodsDto(AlipayModel):
    contract_code: Optional[str] = None
    data_source: Optional[str] = None
    is_apply_directory_mall: Optional[str] = None
    minimum_purchase_quantity: Optional[str] = None
    quotation_list: Optional[List[AccessQuotationDto]] = None
    source_value: Optional[str] = None
    supplier_id: Optional[str] = None
    tax_rate: Optional[str] = None

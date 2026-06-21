#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomBuyerDTO import EcomBuyerDTO
from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsureAdmitDTO(AlipayModel):
    buyer: Optional[EcomBuyerDTO] = None
    echo_key: Optional[str] = None
    item: Optional[EcomItemDTO] = None
    seller: Optional[EcomSellerDTO] = None

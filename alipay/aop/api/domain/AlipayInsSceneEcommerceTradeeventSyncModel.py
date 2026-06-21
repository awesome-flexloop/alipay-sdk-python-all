#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcomBuyerDTO import EcomBuyerDTO
from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomOrderDTO import EcomOrderDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.domain.InsureCertificateDTO import InsureCertificateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommerceTradeeventSyncModel(AlipayModel):
    buyer: Optional[EcomBuyerDTO] = None
    event_type: Optional[str] = None
    insure_certificates: Optional[List[InsureCertificateDTO]] = None
    item: Optional[EcomItemDTO] = None
    order_dto: Optional[EcomOrderDTO] = None
    partner_org_id: Optional[str] = None
    seller: Optional[EcomSellerDTO] = None

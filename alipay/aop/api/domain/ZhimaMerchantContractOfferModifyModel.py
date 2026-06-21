#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantContractOfferModifyModel(AlipayModel):
    contract_content: Optional[str] = None
    contract_principal_desc: Optional[str] = None
    contract_principal_logo: Optional[str] = None
    fufilment_callback_url: Optional[str] = None
    fufilment_desc: Optional[str] = None
    offer_creater_id: Optional[str] = None
    offer_creater_type: Optional[str] = None
    offer_no: Optional[str] = None
    service_id: Optional[str] = None

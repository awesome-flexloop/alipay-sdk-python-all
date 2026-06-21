#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcServiceOrderBatchqueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    buyer_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    order_id_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    service_id_list: Optional[str] = None
    service_type_list: Optional[str] = None

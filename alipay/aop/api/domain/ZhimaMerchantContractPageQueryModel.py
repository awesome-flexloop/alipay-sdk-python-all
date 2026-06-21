#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantContractPageQueryModel(AlipayModel):
    begin_time: Optional[str] = None
    contract_status_list: Optional[str] = None
    current_page: Optional[str] = None
    end_time: Optional[str] = None
    include_event_detail: Optional[str] = None
    include_item: Optional[str] = None
    offer_no: Optional[str] = None
    page_size: Optional[str] = None
    sign_principal_id: Optional[str] = None

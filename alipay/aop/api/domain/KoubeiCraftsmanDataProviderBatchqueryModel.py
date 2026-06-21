#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCraftsmanDataProviderBatchqueryModel(AlipayModel):
    auth_code: Optional[str] = None
    craftsman_ids: Optional[str] = None
    out_craftsman_ids: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    qr_code_shop_id: Optional[str] = None
    recommend: Optional[str] = None
    shop_id: Optional[str] = None

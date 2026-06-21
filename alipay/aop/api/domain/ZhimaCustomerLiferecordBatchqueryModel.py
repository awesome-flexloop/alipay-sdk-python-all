#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerLiferecordBatchqueryModel(AlipayModel):
    merchant_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_nos: Optional[str] = None
    status_list: Optional[str] = None
    template_ids: Optional[str] = None
    user_id: Optional[str] = None

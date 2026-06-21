#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceAnthotlinemngCalldetailBatchqueryModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_sign: Optional[str] = None
    called_number: Optional[str] = None
    calling_number: Optional[str] = None
    contact_id: Optional[str] = None
    contact_type: Optional[str] = None
    end_time: Optional[str] = None
    instance_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    sort_order: Optional[str] = None
    start_time: Optional[str] = None

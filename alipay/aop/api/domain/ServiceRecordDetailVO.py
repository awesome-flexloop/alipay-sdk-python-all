#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceRecordDetailVO(AlipayModel):
    customer_cert_no: Optional[str] = None
    customer_id: Optional[str] = None
    customer_phone: Optional[str] = None
    end_time: Optional[str] = None
    memo: Optional[str] = None
    out_biz_no: Optional[str] = None
    request_id: Optional[str] = None
    service_record_id: Optional[str] = None
    service_source: Optional[str] = None
    start_time: Optional[str] = None

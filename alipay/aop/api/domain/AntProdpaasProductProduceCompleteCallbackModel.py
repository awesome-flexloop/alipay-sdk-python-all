#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SupplierAppendixUrl import SupplierAppendixUrl
from alipay.aop.api.domain.SupplierItemAttrField import SupplierItemAttrField
from alipay.aop.api.domain.SupplierProduceBatch import SupplierProduceBatch
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntProdpaasProductProduceCompleteCallbackModel(AlipayModel):
    abnormal_feedback: Optional[str] = None
    abnormal_reason: Optional[str] = None
    actual_amount: Optional[str] = None
    actual_end_time: Optional[str] = None
    appendix_urls: Optional[List[SupplierAppendixUrl]] = None
    batch_flag: Optional[str] = None
    batch_no: Optional[str] = None
    batchs: Optional[List[SupplierProduceBatch]] = None
    extend_pros: Optional[List[SupplierItemAttrField]] = None
    last_batch_flag: Optional[str] = None
    plan_end_time: Optional[str] = None
    plan_start_time: Optional[str] = None
    produce_order_code: Optional[str] = None

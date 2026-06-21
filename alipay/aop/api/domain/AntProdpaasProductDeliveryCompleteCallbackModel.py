#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SupplierDeliveryBatch import SupplierDeliveryBatch
from alipay.aop.api.domain.SupplierItemAttrField import SupplierItemAttrField
from alipay.aop.api.domain.SupplierLogisticsInfo import SupplierLogisticsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntProdpaasProductDeliveryCompleteCallbackModel(AlipayModel):
    abnormal_feedback: Optional[str] = None
    abnormal_reason: Optional[str] = None
    actual_amount: Optional[str] = None
    batch_no: Optional[str] = None
    batchs: Optional[List[SupplierDeliveryBatch]] = None
    delivery_order_code: Optional[str] = None
    expire_date: Optional[str] = None
    extend_pros: Optional[SupplierItemAttrField] = None
    logistics_info: Optional[List[SupplierLogisticsInfo]] = None
    plan_amount: Optional[str] = None
    produce_code: Optional[str] = None
    product_date: Optional[str] = None
    warehouse_code: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AutoRentPhaseRiskDetail import AutoRentPhaseRiskDetail
from alipay.aop.api.domain.OverdueDetail import OverdueDetail
from alipay.aop.api.domain.RentCustomerDetail import RentCustomerDetail
from alipay.aop.api.domain.RentDeliveryDetail import RentDeliveryDetail
from alipay.aop.api.domain.RentItemDetail import RentItemDetail
from alipay.aop.api.domain.RentManualRiskDetail import RentManualRiskDetail
from alipay.aop.api.domain.RentPriceDetail import RentPriceDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudTraasMpcmrchOrderModifyModel(AlipayModel):
    customer_detail: Optional[RentCustomerDetail] = None
    customer_id: Optional[str] = None
    customer_type: Optional[str] = None
    delivery_detail: Optional[RentDeliveryDetail] = None
    item_detail: Optional[RentItemDetail] = None
    manual_risk_detail: Optional[RentManualRiskDetail] = None
    order_create_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    overdue_detail: Optional[OverdueDetail] = None
    phase_risk_details: Optional[List[AutoRentPhaseRiskDetail]] = None
    price_detail: Optional[RentPriceDetail] = None
    source: Optional[str] = None
    status: Optional[str] = None

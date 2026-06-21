#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExaminationBookInfo import ExaminationBookInfo
from alipay.aop.api.domain.ExaminationCheckInfo import ExaminationCheckInfo
from alipay.aop.api.domain.ExaminationDeliverInfo import ExaminationDeliverInfo
from alipay.aop.api.domain.ExaminationItemVO import ExaminationItemVO
from alipay.aop.api.domain.ExaminationPayInfo import ExaminationPayInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Examination(AlipayModel):
    application_id: Optional[str] = None
    book_info: Optional[ExaminationBookInfo] = None
    check_info: Optional[ExaminationCheckInfo] = None
    deliver_info: Optional[ExaminationDeliverInfo] = None
    fulfillment_status: Optional[str] = None
    items: Optional[List[ExaminationItemVO]] = None
    order_no: Optional[str] = None
    pay_info: Optional[ExaminationPayInfo] = None
    relation_order_no: Optional[str] = None
    seller_code: Optional[str] = None
    source: Optional[str] = None
    store_code: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    unique_no: Optional[str] = None

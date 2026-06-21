#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EduOrderCourseDetail import EduOrderCourseDetail
from alipay.aop.api.domain.EduOrderPaymentDetail import EduOrderPaymentDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFhyeduOrderSyncModel(AlipayModel):
    course_detail_list: Optional[List[EduOrderCourseDetail]] = None
    create_time: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    inst_phone: Optional[str] = None
    last_payment_time: Optional[str] = None
    order_id: Optional[str] = None
    payment_list: Optional[List[EduOrderPaymentDetail]] = None
    student_id: Optional[str] = None
    student_name: Optional[str] = None

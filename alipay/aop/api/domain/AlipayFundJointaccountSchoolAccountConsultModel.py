#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountSchoolAccountConsultModel(AlipayModel):
    biz_scene: Optional[str] = None
    face_id: Optional[str] = None
    master_open_id: Optional[str] = None
    master_user_id: Optional[str] = None
    product_code: Optional[str] = None
    school_sign_type: Optional[str] = None
    student_cert_no: Optional[str] = None
    student_cert_type: Optional[str] = None
    student_name: Optional[str] = None

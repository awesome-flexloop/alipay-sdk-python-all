#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceKidsAccountCreateModel(AlipayModel):
    child_cert_no: Optional[str] = None
    child_cert_type: Optional[str] = None
    child_name: Optional[str] = None
    class_name: Optional[str] = None
    contact_mobile: Optional[str] = None
    out_biz_id: Optional[str] = None
    out_biz_type: Optional[str] = None
    parent_open_id: Optional[str] = None
    parent_uid: Optional[str] = None
    scene_code: Optional[str] = None
    school_id: Optional[str] = None
    student_no: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateScenePhotoremoteApplyModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    image_content: Optional[str] = None
    out_photo_id: Optional[str] = None
    out_user_id: Optional[str] = None
    parent_phone_number: Optional[str] = None
    school_std_code: Optional[str] = None
    student_name: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalLargermodelRecognitionCheckModel(AlipayModel):
    app_type: Optional[str] = None
    business_type: Optional[str] = None
    channel_type: Optional[str] = None
    field_id: Optional[str] = None
    org_id: Optional[str] = None
    out_user_id: Optional[str] = None
    out_user_type: Optional[str] = None
    scene_code: Optional[str] = None
    url: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FaceAbilityExtInfo(AlipayModel):
    age: Optional[str] = None
    algfactors: Optional[str] = None
    blur: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    channel: Optional[str] = None
    choose_face_rule: Optional[str] = None
    face_data_type: Optional[str] = None
    feature: Optional[str] = None
    hasrisk: Optional[str] = None
    joint_quality: Optional[str] = None
    light: Optional[str] = None
    occlusion: Optional[str] = None
    pose: Optional[str] = None
    quality: Optional[str] = None
    quality_code: Optional[str] = None
    qualityok: Optional[str] = None
    rect: Optional[str] = None
    sex: Optional[str] = None
    source: Optional[str] = None

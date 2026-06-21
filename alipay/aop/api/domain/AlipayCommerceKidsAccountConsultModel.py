#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InfoSource import InfoSource
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceKidsAccountConsultModel(AlipayModel):
    child_cert_no: Optional[str] = None
    child_cert_type: Optional[str] = None
    info_source: Optional[InfoSource] = None
    operator_open_id: Optional[str] = None
    operator_uid: Optional[str] = None
    parent_open_id: Optional[str] = None
    parent_uid: Optional[str] = None
    scene_code: Optional[str] = None

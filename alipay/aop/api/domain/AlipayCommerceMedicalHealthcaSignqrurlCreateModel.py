#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthcaSignqrurlCreateModel(AlipayModel):
    biz_type: Optional[str] = None
    file_id: Optional[str] = None
    file_name: Optional[str] = None
    pos_page: Optional[str] = None
    pos_x: Optional[str] = None
    pos_y: Optional[str] = None
    redirect_url: Optional[str] = None
    request_id: Optional[str] = None
    seal_height: Optional[str] = None
    seal_width: Optional[str] = None
    sign_id_card_no: Optional[str] = None
    sign_name: Optional[str] = None
    source_url: Optional[str] = None

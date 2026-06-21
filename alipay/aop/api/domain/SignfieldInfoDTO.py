#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignfieldInfoDTO(AlipayModel):
    file_id: Optional[str] = None
    free_sign: Optional[str] = None
    pos_page: Optional[str] = None
    pos_page_end: Optional[str] = None
    pos_x: Optional[str] = None
    pos_y: Optional[str] = None
    position_type: Optional[str] = None
    sign_area_type: Optional[str] = None

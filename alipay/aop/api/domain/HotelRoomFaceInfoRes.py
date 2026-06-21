#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HotelRoomFaceInfoRes(AlipayModel):
    account_type: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_user_id: Optional[str] = None
    out_face_id: Optional[str] = None

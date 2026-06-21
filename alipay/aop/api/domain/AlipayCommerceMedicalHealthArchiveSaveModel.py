#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthArchiveSaveModel(AlipayModel):
    chat_id: Optional[str] = None
    data: Optional[str] = None
    data_id: Optional[str] = None
    data_name: Optional[str] = None
    data_source: Optional[str] = None
    data_sub_type: Optional[str] = None
    data_type: Optional[str] = None
    open_id: Optional[str] = None
    pic_type: Optional[str] = None
    pic_url: Optional[str] = None
    session_id: Optional[str] = None
    user_card_no: Optional[str] = None
    user_cert_type: Optional[str] = None
    user_id: Optional[str] = None

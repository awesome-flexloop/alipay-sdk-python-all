#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PersonSimpleVO(AlipayModel):
    cert_id: Optional[str] = None
    id_country: Optional[str] = None
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    memo: Optional[str] = None
    nick_name: Optional[str] = None
    person_classfy_type: Optional[str] = None
    person_gender: Optional[str] = None
    person_id: Optional[str] = None
    person_name: Optional[str] = None
    person_name_en: Optional[str] = None
    work_no: Optional[str] = None

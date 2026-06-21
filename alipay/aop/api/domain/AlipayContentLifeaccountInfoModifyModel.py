#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLifeaccountInfoModifyModel(AlipayModel):
    doctor_desc: Optional[str] = None
    hdf_id_encrypted: Optional[str] = None
    logo_url: Optional[str] = None
    public_desc: Optional[str] = None
    public_id: Optional[str] = None
    public_name: Optional[str] = None

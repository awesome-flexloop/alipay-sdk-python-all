#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LegalRepresentativeInfo(AlipayModel):
    legal_representative_cert_indate: Optional[str] = None
    legal_representative_cert_no: Optional[str] = None
    legal_representative_cert_pic_back: Optional[str] = None
    legal_representative_cert_pic_front: Optional[str] = None
    legal_representative_cert_type: Optional[str] = None
    legal_representative_name: Optional[str] = None

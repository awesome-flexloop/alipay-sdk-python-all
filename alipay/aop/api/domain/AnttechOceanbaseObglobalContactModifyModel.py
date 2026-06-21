#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UpdateContactRequest import UpdateContactRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalContactModifyModel(AlipayModel):
    update_contact_request: Optional[UpdateContactRequest] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreateContactRequest import CreateContactRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalContactCreateModel(AlipayModel):
    create_contact_request: Optional[CreateContactRequest] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeleteContactRequest import DeleteContactRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalContactDeleteModel(AlipayModel):
    delete_contact_request: Optional[DeleteContactRequest] = None

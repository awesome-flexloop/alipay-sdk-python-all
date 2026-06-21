#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FileUploadExtraParam(AlipayModel):
    extern_upload: Optional[str] = None
    file_encrypt_type: Optional[str] = None

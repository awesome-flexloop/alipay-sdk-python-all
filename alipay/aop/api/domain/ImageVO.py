#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ImageVO(AlipayModel):
    create_time: Optional[str] = None
    file_name: Optional[str] = None
    height: Optional[str] = None
    image_directory_id: Optional[str] = None
    image_id: Optional[str] = None
    image_index_id: Optional[str] = None
    image_url: Optional[str] = None
    modify_time: Optional[str] = None
    width: Optional[str] = None

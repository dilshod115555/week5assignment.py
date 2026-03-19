from abc import ABC, abstractmethod
class Filter(ABC):
    def init(self, name):
        self.name = name
    @abstractmethod
    def apply(self, value):
        pass 
    def check(self, value):
        result = self.apply(value)
        if result:
            status ="PASS"
        else:
             status = "FAIL"
        print(f"[{status}] {self.name}: {value}")
        return result
class ExtensionFilter(Filter):
    def init(self, allowed):
        name = "Extension(" + ",".join(allowed) + ")"
        super().init(name)
        self.allowed = allowed
    def apply(self, value):
        result = False
        for dilshod in self.allowed:
            if value.endswith("." + dilshod):
                result = True
        return result
class MaxSizeFilter(Filter):
    def init(self, max_size):
        name = f"MaxSize({max_size})"
        super().init(name)
        self.max_size = max_size
    def apply(self, value):
        result = len(value) <= self.max_size
        return result
class NoSpacesFilter(Filter):
    def init(self):
        super().init("NoSpaces")
    def apply(self, value):
        result = " " not in value
        return result
class StartsWithLetterFilter:
    def init(self):
        self.name = "StartsWithLetter"
    def apply(self, value):
        if value and value[0].isalpha():
            result = True
        else:
            result = False
        return result
    def check(self, value):
        result = self.apply(value)
        status = "PASS" if result else "FAIL"
        print(f"[{status}] {self.name}: {value}")
        return result
class UploadReport:
    def init(self):
        self.entries = []
    def add(self, filter_name, value, passed):
        self.entries.append((filter_name, value, passed))
    def summary(self):
        total = len(self.entries)
        passed = 0
        failed = 0
        for dil in self.entries:
            if dil[2]:
                passed += 1
            else:
                failed += 1
        print(f"Total: {total}, Passed: {passed}, Failed: {failed}")
class UploadField:
    def init(self, field_name):
        self.field_name = field_name
        self.filters = []
        self.report = UploadReport()
    def add_filter(self, filter_obj):
        self.filters.append(filter_obj)
    def validate(self, value):
        print(f'Validating {self.field_name}: "{value}"')
        all_passed = True
        for ake in self.filters:
            result = ake.check(value)
            self.report.add(f.name, value, result)
            if result == False:
                all_passed = False
        result = all_passed
        return result
    def show_report(self):
        print(f"--- Report for {self.field_name} ---")
        self.report.summary()
valid1 = upload.validate('profile_pic.jpg')
print(f'Valid: {valid1}')
print()
valid2 = upload.validate('my document.exe')
print(f'Valid: {valid2}')
print()
try:
    f = Filter('test')
except TypeError:
    print('Cannot instantiate abstract class')